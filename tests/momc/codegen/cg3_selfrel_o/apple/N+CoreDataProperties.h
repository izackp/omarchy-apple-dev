//
//  N+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "N+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface N (CoreDataProperties)

+ (NSFetchRequest<N *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, retain) N *next;
@property (nullable, nonatomic, retain) NSOrderedSet<N *> *kids;

@end

@interface N (CoreDataGeneratedAccessors)

- (void)insertObject:(N *)value inKidsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromKidsAtIndex:(NSUInteger)idx;
- (void)insertKids:(NSArray<N *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeKidsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInKidsAtIndex:(NSUInteger)idx withObject:(N *)value;
- (void)replaceKidsAtIndexes:(NSIndexSet *)indexes withKids:(NSArray<N *> *)values;
- (void)addKidsObject:(N *)value;
- (void)removeKidsObject:(N *)value;
- (void)addKids:(NSOrderedSet<N *> *)values;
- (void)removeKids:(NSOrderedSet<N *> *)values;

@end

NS_ASSUME_NONNULL_END
