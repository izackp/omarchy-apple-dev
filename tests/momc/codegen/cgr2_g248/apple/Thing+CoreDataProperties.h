//
//  Thing+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Thing.h"


NS_ASSUME_NONNULL_BEGIN

@interface Thing (CoreDataProperties)

+ (NSFetchRequest<Thing *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *y;
@property (nullable, nonatomic, retain) Zed *alpha;
@property (nullable, nonatomic, retain) NSSet<NSManagedObject *> *URL;

@end

@interface Thing (CoreDataGeneratedAccessors)

- (void)addURLObject:(NSManagedObject *)value;
- (void)removeURLObject:(NSManagedObject *)value;
- (void)addURL:(NSSet<NSManagedObject *> *)values;
- (void)removeURL:(NSSet<NSManagedObject *> *)values;

@end

NS_ASSUME_NONNULL_END
