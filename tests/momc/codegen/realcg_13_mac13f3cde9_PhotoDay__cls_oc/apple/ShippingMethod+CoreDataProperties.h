//
//  ShippingMethod+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".ShippingMethod+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface ShippingMethod (CoreDataProperties)

+ (NSFetchRequest<ShippingMethod *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL bulk;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSDate *holidayCutoffDate;
@property (nullable, nonatomic, copy) NSString *holidayCutoffMessage;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSNumber *maxTransitDays;
@property (nullable, nonatomic, copy) NSNumber *minTransitDays;
@property (nonatomic) int32_t rateCents;
@property (nonatomic) BOOL showBusinessDays;
@property (nullable, nonatomic, retain) NSOrderedSet<Cart *> *associatedCarts;

@end

@interface ShippingMethod (CoreDataGeneratedAccessors)

- (void)insertObject:(Cart *)value inAssociatedCartsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromAssociatedCartsAtIndex:(NSUInteger)idx;
- (void)insertAssociatedCarts:(NSArray<Cart *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeAssociatedCartsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInAssociatedCartsAtIndex:(NSUInteger)idx withObject:(Cart *)value;
- (void)replaceAssociatedCartsAtIndexes:(NSIndexSet *)indexes withAssociatedCarts:(NSArray<Cart *> *)values;
- (void)addAssociatedCartsObject:(Cart *)value;
- (void)removeAssociatedCartsObject:(Cart *)value;
- (void)addAssociatedCarts:(NSOrderedSet<Cart *> *)values;
- (void)removeAssociatedCarts:(NSOrderedSet<Cart *> *)values;

@end

NS_ASSUME_NONNULL_END
