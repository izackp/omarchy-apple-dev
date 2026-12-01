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
@property (nullable, nonatomic, retain) NSObject *autoCompleteTextNode;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *currency;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) int32_t price;
@property (nonatomic) int16_t quantity;
@property (nullable, nonatomic, copy) NSString *type;
@property (nullable, nonatomic, retain) Cart *cart;
@property (nullable, nonatomic, retain) NSOrderedSet<DigitalDownloadLink *> *digitalDownloadLinks;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItemProduct *> *orderItemProducts;
@property (nullable, nonatomic, retain) PriceSheetItem *priceSheetItem;

@end

@interface OrderItem (CoreDataGeneratedAccessors)

- (void)insertObject:(DigitalDownloadLink *)value inDigitalDownloadLinksAtIndex:(NSUInteger)idx;
- (void)removeObjectFromDigitalDownloadLinksAtIndex:(NSUInteger)idx;
- (void)insertDigitalDownloadLinks:(NSArray<DigitalDownloadLink *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeDigitalDownloadLinksAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInDigitalDownloadLinksAtIndex:(NSUInteger)idx withObject:(DigitalDownloadLink *)value;
- (void)replaceDigitalDownloadLinksAtIndexes:(NSIndexSet *)indexes withDigitalDownloadLinks:(NSArray<DigitalDownloadLink *> *)values;
- (void)addDigitalDownloadLinksObject:(DigitalDownloadLink *)value;
- (void)removeDigitalDownloadLinksObject:(DigitalDownloadLink *)value;
- (void)addDigitalDownloadLinks:(NSOrderedSet<DigitalDownloadLink *> *)values;
- (void)removeDigitalDownloadLinks:(NSOrderedSet<DigitalDownloadLink *> *)values;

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
