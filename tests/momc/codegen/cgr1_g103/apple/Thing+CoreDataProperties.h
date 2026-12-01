//
//  Thing+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Thing+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Thing (CoreDataProperties)

+ (NSFetchRequest<Thing *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSURL *owner;
@property (nullable, nonatomic, copy) NSNumber *my_rel7;
@property (nullable, nonatomic, copy) NSNumber *y3;
@property (nullable, nonatomic, copy) NSUUID *info;
@property (nullable, nonatomic, retain) NSOrderedSet<Dog *> *count;
@property (nullable, nonatomic, retain) NSSet<B *> *NSThing;

@end

@interface Thing (CoreDataGeneratedAccessors)

- (void)insertObject:(Dog *)value inCountAtIndex:(NSUInteger)idx;
- (void)removeObjectFromCountAtIndex:(NSUInteger)idx;
- (void)insertCount:(NSArray<Dog *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeCountAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInCountAtIndex:(NSUInteger)idx withObject:(Dog *)value;
- (void)replaceCountAtIndexes:(NSIndexSet *)indexes withCount:(NSArray<Dog *> *)values;
- (void)addCountObject:(Dog *)value;
- (void)removeCountObject:(Dog *)value;
- (void)addCount:(NSOrderedSet<Dog *> *)values;
- (void)removeCount:(NSOrderedSet<Dog *> *)values;

- (void)addNSThingObject:(B *)value;
- (void)removeNSThingObject:(B *)value;
- (void)addNSThing:(NSSet<B *> *)values;
- (void)removeNSThing:(NSSet<B *> *)values;

@end

NS_ASSUME_NONNULL_END
