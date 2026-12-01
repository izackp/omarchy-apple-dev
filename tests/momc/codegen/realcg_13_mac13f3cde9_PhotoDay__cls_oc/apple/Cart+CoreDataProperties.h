//
//  Cart+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Cart+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Cart (CoreDataProperties)

+ (NSFetchRequest<Cart *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *accessId;
@property (nullable, nonatomic, retain) NSObject *autoCompleteTextNode;
@property (nonatomic) BOOL basicRetouchEnabled;
@property (nonatomic) int32_t basicRetouchItemCount;
@property (nonatomic) int32_t basicRetouchItemsPriceCents;
@property (nonatomic) int32_t basicRetouchPriceCents;
@property (nonatomic) BOOL basicRetouchReviewRequired;
@property (nullable, nonatomic, copy) NSString *cachedOfferCode;
@property (nonatomic) int32_t credit;
@property (nullable, nonatomic, copy) NSString *currency;
@property (nonatomic) BOOL digitalDownloadsOnly;
@property (nullable, nonatomic, copy) NSString *estimatedDelivery;
@property (nonatomic) int32_t handling;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *jobId;
@property (nonatomic) int32_t offerDiscount;
@property (nullable, nonatomic, copy) NSString *offerError;
@property (nonatomic) BOOL offerInvalid;
@property (nonatomic) int32_t orderItemsCount;
@property (nullable, nonatomic, copy) NSString *orderNumber;
@property (nonatomic) BOOL seenRetouching;
@property (nonatomic) int32_t shipping;
@property (nonatomic) int32_t shippingRateCents;
@property (nullable, nonatomic, copy) NSString *status;
@property (nullable, nonatomic, copy) NSDate *submittedAt;
@property (nonatomic) int32_t subtotal;
@property (nonatomic) int32_t taxes;
@property (nonatomic) int32_t total;
@property (nonatomic) int32_t totalDiscount;
@property (nullable, nonatomic, copy) NSString *trackingNumber;
@property (nullable, nonatomic, retain) OrderAddress *address;
@property (nullable, nonatomic, retain) NSOrderedSet<Offer *> *availableOffers;
@property (nullable, nonatomic, retain) BulkInfo *bulkShip;
@property (nullable, nonatomic, retain) NSOrderedSet<GiftCard *> *giftCardList;
@property (nullable, nonatomic, retain) Job *job;
@property (nullable, nonatomic, retain) Offer *offer;
@property (nullable, nonatomic, retain) NSOrderedSet<OrderItem *> *orderItems;
@property (nullable, nonatomic, retain) NSSet<GalleryItem *> *seenPhotos;
@property (nullable, nonatomic, retain) ShippingMethod *shippingRate;
@property (nullable, nonatomic, retain) NSOrderedSet<ShippingMethod *> *shippingRates;
@property (nullable, nonatomic, retain) User *user;

@end

@interface Cart (CoreDataGeneratedAccessors)

- (void)insertObject:(Offer *)value inAvailableOffersAtIndex:(NSUInteger)idx;
- (void)removeObjectFromAvailableOffersAtIndex:(NSUInteger)idx;
- (void)insertAvailableOffers:(NSArray<Offer *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeAvailableOffersAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInAvailableOffersAtIndex:(NSUInteger)idx withObject:(Offer *)value;
- (void)replaceAvailableOffersAtIndexes:(NSIndexSet *)indexes withAvailableOffers:(NSArray<Offer *> *)values;
- (void)addAvailableOffersObject:(Offer *)value;
- (void)removeAvailableOffersObject:(Offer *)value;
- (void)addAvailableOffers:(NSOrderedSet<Offer *> *)values;
- (void)removeAvailableOffers:(NSOrderedSet<Offer *> *)values;

- (void)insertObject:(GiftCard *)value inGiftCardListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromGiftCardListAtIndex:(NSUInteger)idx;
- (void)insertGiftCardList:(NSArray<GiftCard *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeGiftCardListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInGiftCardListAtIndex:(NSUInteger)idx withObject:(GiftCard *)value;
- (void)replaceGiftCardListAtIndexes:(NSIndexSet *)indexes withGiftCardList:(NSArray<GiftCard *> *)values;
- (void)addGiftCardListObject:(GiftCard *)value;
- (void)removeGiftCardListObject:(GiftCard *)value;
- (void)addGiftCardList:(NSOrderedSet<GiftCard *> *)values;
- (void)removeGiftCardList:(NSOrderedSet<GiftCard *> *)values;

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

- (void)addSeenPhotosObject:(GalleryItem *)value;
- (void)removeSeenPhotosObject:(GalleryItem *)value;
- (void)addSeenPhotos:(NSSet<GalleryItem *> *)values;
- (void)removeSeenPhotos:(NSSet<GalleryItem *> *)values;

- (void)insertObject:(ShippingMethod *)value inShippingRatesAtIndex:(NSUInteger)idx;
- (void)removeObjectFromShippingRatesAtIndex:(NSUInteger)idx;
- (void)insertShippingRates:(NSArray<ShippingMethod *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeShippingRatesAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInShippingRatesAtIndex:(NSUInteger)idx withObject:(ShippingMethod *)value;
- (void)replaceShippingRatesAtIndexes:(NSIndexSet *)indexes withShippingRates:(NSArray<ShippingMethod *> *)values;
- (void)addShippingRatesObject:(ShippingMethod *)value;
- (void)removeShippingRatesObject:(ShippingMethod *)value;
- (void)addShippingRates:(NSOrderedSet<ShippingMethod *> *)values;
- (void)removeShippingRates:(NSOrderedSet<ShippingMethod *> *)values;

@end

NS_ASSUME_NONNULL_END
