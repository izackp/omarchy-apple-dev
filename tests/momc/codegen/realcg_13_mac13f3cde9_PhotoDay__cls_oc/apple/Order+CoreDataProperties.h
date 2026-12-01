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

@property (nonatomic) int32_t basicRetouchItemCount;
@property (nonatomic) int32_t basicRetouchItemsPriceCents;
@property (nonatomic) int32_t basicRetouchPriceCents;
@property (nonatomic) int64_t credit;
@property (nullable, nonatomic, copy) NSString *deliveryNote;
@property (nullable, nonatomic, copy) NSString *estimatedDelivery;
@property (nonatomic) int64_t giftCardDiscount;
@property (nonatomic) int64_t handling;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL isBulkShip;
@property (nullable, nonatomic, copy) NSString *num;
@property (nonatomic) int64_t offerDiscount;
@property (nonatomic) int64_t shipping;
@property (nullable, nonatomic, copy) NSString *status;
@property (nullable, nonatomic, copy) NSDate *submittedAt;
@property (nonatomic) int64_t subtotal;
@property (nonatomic) int64_t taxes;
@property (nonatomic) int64_t total;
@property (nullable, nonatomic, copy) NSString *trackingNumber;
@property (nullable, nonatomic, retain) OrderAddress *address;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItem *> *orderItems;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)insertObject:(OrderItem *)value inOrderItemsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderItemsAtIndex:(NSUInteger)idx;
- (void)insertOrderItems:(NSArray<OrderItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderItemsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderItemsAtIndex:(NSUInteger)idx withObject:(OrderItem *)value;
- (void)replaceOrderItemsAtIndexes:(NSIndexSet *)indexes withOrderItems:(NSArray<OrderItem *> *)values;
- (void)addOrderItemsObject:(OrderItem *)value;
- (void)removeOrderItemsObject:(OrderItem *)value;
- (void)addOrderItems:(NSOrderedSet<OrderItem *> *)values;
- (void)removeOrderItems:(NSOrderedSet<OrderItem *> *)values;

@end

NS_ASSUME_NONNULL_END
