//
//  Cart+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Cart+CoreDataProperties.h"

@implementation Cart (CoreDataProperties)

+ (NSFetchRequest<Cart *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Cart"];
}

@dynamic accessId;
@dynamic autoCompleteTextNode;
@dynamic basicRetouchEnabled;
@dynamic basicRetouchItemCount;
@dynamic basicRetouchItemsPriceCents;
@dynamic basicRetouchPriceCents;
@dynamic basicRetouchReviewRequired;
@dynamic cachedOfferCode;
@dynamic credit;
@dynamic currency;
@dynamic digitalDownloadsOnly;
@dynamic estimatedDelivery;
@dynamic handling;
@dynamic identifier;
@dynamic jobId;
@dynamic offerDiscount;
@dynamic offerError;
@dynamic offerInvalid;
@dynamic orderItemsCount;
@dynamic orderNumber;
@dynamic seenRetouching;
@dynamic shipping;
@dynamic shippingRateCents;
@dynamic status;
@dynamic submittedAt;
@dynamic subtotal;
@dynamic taxes;
@dynamic total;
@dynamic totalDiscount;
@dynamic trackingNumber;
@dynamic address;
@dynamic availableOffers;
@dynamic bulkShip;
@dynamic giftCardList;
@dynamic job;
@dynamic offer;
@dynamic orderItems;
@dynamic seenPhotos;
@dynamic shippingRate;
@dynamic shippingRates;
@dynamic user;

@end
