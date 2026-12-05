// tests/mapc/probes/mkmap.m -- see regenerate.sh.
// mkmap SRC.xcdatamodel DST.xcdatamodel OUT.xcmappingmodel [EDITS.json]
// Authors a mapping model the way Xcode's "New Mapping Model" does: both models read with
// Xcode's own model classes (CDMModelManager, legacyRepresentation = XDPMModel), the default
// mappings generated, and the XML store saved.
#import <Foundation/Foundation.h>
#import <CoreData/CoreData.h>
#include <dlfcn.h>
@interface NSObject (XcodePrivate)
+ (void)initializeApplicationDirectoryName:(NSString *)n;
+ (void)setDefaultDeveloperPathsClass:(Class)c;
+ (id)defaultPaths;
+ (BOOL)loadAllPlatformsReturningError:(NSError **)e;
+ (id)modelForURL:(NSURL *)u error:(NSError **)e;
- (id)legacyRepresentation;
- (id)initWithFilePath:(NSString *)p undoManager:(id)u readOnly:(BOOL)r;
- (id)mappingModelInstance;
- (void)setSourceModelPath:(NSString *)p;
- (void)setDestinationModelPath:(NSString *)p;
- (void)setSourceModel:(id)m;
- (void)setDestinationModel:(id)m;
- (void)updateSourceModelWithModel:(id)m;
- (void)updateDestinationModelWithModel:(id)m;
- (void)generateDefaultMappings;
- (BOOL)saveContextToPath:(NSString *)p error:(NSError **)e;
@end
int main(int argc, char **argv) { @autoreleasepool {
  if (argc < 4) { fprintf(stderr, "usage: mkmap SRC.xcdatamodel DST.xcdatamodel OUT.xcmappingmodel\n"); return 2; }
  if (!dlopen("/Applications/Xcode.app/Contents/PlugIns/IDEModelFoundation.framework/Versions/A/IDEModelFoundation", RTLD_NOW)) {
    fprintf(stderr, "%s\n", dlerror()); return 1;
  }
  Class DP = NSClassFromString(@"DVTDeveloperPaths"), IP = NSClassFromString(@"IDEDeveloperPaths");
  [DP initializeApplicationDirectoryName:@"Xcode"];
  [DP setDefaultDeveloperPathsClass:IP];
  [IP defaultPaths];
  NSError *e = nil;
  [NSClassFromString(@"DVTPlatform") loadAllPlatformsReturningError:&e];
  id models[2], cdms[2];
  for (int i = 0; i < 2; i++) {
    id cdm = [NSClassFromString(@"CDMModelManager") modelForURL:[NSURL fileURLWithPath:@(argv[1 + i])] error:&e];
    if (!cdm) { fprintf(stderr, "load %s: %s\n", argv[1 + i], e.description.UTF8String); return 1; }
    cdms[i] = cdm;
    models[i] = [cdm legacyRepresentation];
  }
  NSString *out = @(argv[3]);
  [[NSFileManager defaultManager] createDirectoryAtPath:out withIntermediateDirectories:YES attributes:nil error:nil];
  NSString *xml = [out stringByAppendingPathComponent:@"xcmapping.xml"];
  id mgr = [[NSClassFromString(@"XDMappingModelManager") alloc] initWithFilePath:out undoManager:nil readOnly:NO];
  id mm = [mgr mappingModelInstance];
  [mm setSourceModelPath:@(argv[1])];
  [mm setDestinationModelPath:@(argv[2])];
  // the setters take the CDMModel (they store its legacy XDPMModel archive)
  [mm setSourceModel:cdms[0]];
  [mm setDestinationModel:cdms[1]];
  [mm generateDefaultMappings];
  // Edits, as the model editor's inspectors make them (its own setters, through KVC):
  //   [{"em": "Src>Dst", "set": {...}}, {"em": ..., "attr"|"rel": name, "set": {...}},
  //    {"em": ..., "attr"|"rel": name, "delete": true}, {"em": ..., "delete": true},
  //    {"new_em": {...}}, {"em": ..., "call": "addMissingPropertyMappings"}]
  if (argc > 4) {
    NSArray *edits = [NSJSONSerialization JSONObjectWithData:[NSData dataWithContentsOfFile:@(argv[4])] options:0 error:&e];
    if (!edits) { fprintf(stderr, "edits: %s\n", e.description.UTF8String); return 1; }
    NSManagedObjectContext *ctx = [mgr performSelector:@selector(managedObjectContext)];
    for (NSDictionary *ed in edits) {
      if (ed[@"new_em"]) {
        id em = [mgr performSelector:@selector(newModelObjectOfClass:) withObject:NSClassFromString(@"XDDevEntityMapping")];
        [em setValue:mm forKey:@"mappingModel"];
        [em setValuesForKeysWithDictionary:ed[@"new_em"]];
        continue;
      }
      id target = nil;
      for (id em in [mm valueForKey:@"entityMappings"]) {
        NSString *k = [NSString stringWithFormat:@"%@>%@", [em valueForKey:@"sourceName"] ?: @"", [em valueForKey:@"destinationName"] ?: @""];
        if ([k isEqualToString:ed[@"em"]]) target = em;
      }
      if (!target) { fprintf(stderr, "no entity mapping %s\n", [ed[@"em"] UTF8String]); return 1; }
      NSString *pk = ed[@"attr"] ? @"attributeMappings" : (ed[@"rel"] ? @"relationshipMappings" : nil);
      if (pk) {
        NSString *pn = ed[@"attr"] ?: ed[@"rel"];
        id prop = nil;
        for (id pm in [target valueForKey:pk]) if ([[pm valueForKey:@"name"] isEqualToString:pn]) prop = pm;
        if (!prop) { fprintf(stderr, "no property mapping %s\n", pn.UTF8String); return 1; }
        target = prop;
      }
      if ([ed[@"delete"] boolValue]) { [ctx deleteObject:target]; continue; }
      if (ed[@"call"]) { [target performSelector:NSSelectorFromString(ed[@"call"])]; continue; }
      for (NSString *k in ed[@"set"]) {
        id v = ed[@"set"][k];
        [target setValue:(v == [NSNull null] ? nil : v) forKey:k];
      }
    }
  }
  if (![mgr saveContextToPath:out error:&e]) { fprintf(stderr, "save: %s\n", e.description.UTF8String); return 1; }
  return 0;
}}
