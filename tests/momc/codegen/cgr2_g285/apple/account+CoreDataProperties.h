//
//  account+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "account+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface account (CoreDataProperties)

+ (NSFetchRequest<account *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDecimalNumber *alpha;
@property (nullable, nonatomic, copy) NSString *tags;
@property (nullable, nonatomic, copy) NSUUID *delta;
@property (nullable, nonatomic, copy) NSDate *name;
@property (nonatomic) BOOL a;
@property (nonatomic) int64_t _u4;
@property (nullable, nonatomic, retain) NSOrderedSet<Photo *> *Cap8;
@property (nullable, nonatomic, retain) Photo *class_6;

@end

@interface account (CoreDataGeneratedAccessors)

- (void)insertObject:(Photo *)value inCap8AtIndex:(NSUInteger)idx;
- (void)removeObjectFromCap8AtIndex:(NSUInteger)idx;
- (void)insertCap8:(NSArray<Photo *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeCap8AtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInCap8AtIndex:(NSUInteger)idx withObject:(Photo *)value;
- (void)replaceCap8AtIndexes:(NSIndexSet *)indexes withCap8:(NSArray<Photo *> *)values;
- (void)addCap8Object:(Photo *)value;
- (void)removeCap8Object:(Photo *)value;
- (void)addCap8:(NSOrderedSet<Photo *> *)values;
- (void)removeCap8:(NSOrderedSet<Photo *> *)values;

@end

NS_ASSUME_NONNULL_END
