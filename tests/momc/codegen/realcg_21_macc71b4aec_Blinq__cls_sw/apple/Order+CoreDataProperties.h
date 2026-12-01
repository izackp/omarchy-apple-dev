//
//  Order+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Order+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *braintreeToken;
@property (nullable, nonatomic, copy) NSDate *checkoutBy;
@property (nullable, nonatomic, copy) NSString *currentPickupTime;
@property (nullable, nonatomic, copy) NSNumber *identifier;
@property (nullable, nonatomic, copy) NSString *kioskLocation;
@property (nullable, nonatomic, copy) NSString *paymentNonce;
@property (nullable, nonatomic, copy) NSString *pickupLocation;
@property (nullable, nonatomic, copy) NSString *pointsCost;
@property (nullable, nonatomic, copy) NSNumber *pointsPurchasable;
@property (nullable, nonatomic, copy) NSDate *purchasedDate;
@property (nullable, nonatomic, copy) NSNumber *quantity;
@property (nullable, nonatomic, copy) NSNumber *stationId;
@property (nullable, nonatomic, copy) NSString *totalPrice;
@property (nullable, nonatomic, retain) NSOrderedSet<LineItem *> *lineItems;
@property (nullable, nonatomic, retain) NSSet<Station *> *stations;

@end

@interface Order (CoreDataGeneratedAccessors)

- (void)insertObject:(LineItem *)value inLineItemsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromLineItemsAtIndex:(NSUInteger)idx;
- (void)insertLineItems:(NSArray<LineItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeLineItemsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInLineItemsAtIndex:(NSUInteger)idx withObject:(LineItem *)value;
- (void)replaceLineItemsAtIndexes:(NSIndexSet *)indexes withLineItems:(NSArray<LineItem *> *)values;
- (void)addLineItemsObject:(LineItem *)value;
- (void)removeLineItemsObject:(LineItem *)value;
- (void)addLineItems:(NSOrderedSet<LineItem *> *)values;
- (void)removeLineItems:(NSOrderedSet<LineItem *> *)values;

- (void)addStationsObject:(Station *)value;
- (void)removeStationsObject:(Station *)value;
- (void)addStations:(NSSet<Station *> *)values;
- (void)removeStations:(NSSet<Station *> *)values;

@end

NS_ASSUME_NONNULL_END
