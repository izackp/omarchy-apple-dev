//
//  OrderItem+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderItem+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderItem (CoreDataProperties)

+ (NSFetchRequest<OrderItem *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL addedToCart;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *currency;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) int32_t price;
@property (nonatomic) int32_t quantity;
@property (nullable, nonatomic, copy) NSString *type;
@property (nullable, nonatomic, retain) Order *order;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItemProduct *> *orderItemProducts;

@end

@interface OrderItem (CoreDataGeneratedAccessors)

- (void)insertObject:(OrderItemProduct *)value inOrderItemProductsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderItemProductsAtIndex:(NSUInteger)idx;
- (void)insertOrderItemProducts:(NSArray<OrderItemProduct *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderItemProductsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderItemProductsAtIndex:(NSUInteger)idx withObject:(OrderItemProduct *)value;
- (void)replaceOrderItemProductsAtIndexes:(NSIndexSet *)indexes withOrderItemProducts:(NSArray<OrderItemProduct *> *)values;
- (void)addOrderItemProductsObject:(OrderItemProduct *)value;
- (void)removeOrderItemProductsObject:(OrderItemProduct *)value;
- (void)addOrderItemProducts:(NSOrderedSet<OrderItemProduct *> *)values;
- (void)removeOrderItemProducts:(NSOrderedSet<OrderItemProduct *> *)values;

@end

NS_ASSUME_NONNULL_END
