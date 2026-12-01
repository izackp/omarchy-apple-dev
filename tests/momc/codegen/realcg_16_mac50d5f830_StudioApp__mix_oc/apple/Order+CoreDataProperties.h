//
//  Order+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Order+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t basicRetouchCount;
@property (nonatomic) int32_t basicRetouchPrice;
@property (nonatomic) int32_t basicRetouchTotal;
@property (nonatomic) int32_t discount;
@property (nonatomic) int32_t giftCardDiscount;
@property (nullable, nonatomic, copy) NSString *labName;
@property (nonatomic) int32_t offerDiscount;
@property (nonatomic) int32_t shipping;
@property (nonatomic) int32_t subtotal;
@property (nonatomic) int32_t taxes;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItem *> *orderItemList;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)insertObject:(OrderItem *)value inOrderItemListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderItemListAtIndex:(NSUInteger)idx;
- (void)insertOrderItemList:(NSArray<OrderItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderItemListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderItemListAtIndex:(NSUInteger)idx withObject:(OrderItem *)value;
- (void)replaceOrderItemListAtIndexes:(NSIndexSet *)indexes withOrderItemList:(NSArray<OrderItem *> *)values;
- (void)addOrderItemListObject:(OrderItem *)value;
- (void)removeOrderItemListObject:(OrderItem *)value;
- (void)addOrderItemList:(NSOrderedSet<OrderItem *> *)values;
- (void)removeOrderItemList:(NSOrderedSet<OrderItem *> *)values;

@end

NS_ASSUME_NONNULL_END
