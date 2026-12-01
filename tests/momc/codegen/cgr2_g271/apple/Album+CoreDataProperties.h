//
//  Album+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Album.h"


NS_ASSUME_NONNULL_BEGIN

@interface Album (CoreDataProperties)

+ (NSFetchRequest<Album *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) NSData *items1;
@property (nullable, nonatomic, retain) NSOrderedSet<A *> *class_8;
@property (nullable, nonatomic, retain) A *date;
@property (nullable, nonatomic, retain) Album *NSThing;

@end

@interface Album (CoreDataGeneratedAccessors)

- (void)insertObject:(A *)value inClass_8AtIndex:(NSUInteger)idx;
- (void)removeObjectFromClass_8AtIndex:(NSUInteger)idx;
- (void)insertClass_8:(NSArray<A *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeClass_8AtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInClass_8AtIndex:(NSUInteger)idx withObject:(A *)value;
- (void)replaceClass_8AtIndexes:(NSIndexSet *)indexes withClass_8:(NSArray<A *> *)values;
- (void)addClass_8Object:(A *)value;
- (void)removeClass_8Object:(A *)value;
- (void)addClass_8:(NSOrderedSet<A *> *)values;
- (void)removeClass_8:(NSOrderedSet<A *> *)values;

@end

NS_ASSUME_NONNULL_END
