//
//  Order+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Order+CoreDataProperties.h"

@implementation Order (CoreDataProperties)

+ (NSFetchRequest<Order *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Order"];
}

@dynamic braintreeToken;
@dynamic checkoutBy;
@dynamic currentPickupTime;
@dynamic identifier;
@dynamic kioskLocation;
@dynamic paymentNonce;
@dynamic pickupLocation;
@dynamic pointsCost;
@dynamic pointsPurchasable;
@dynamic purchasedDate;
@dynamic quantity;
@dynamic stationId;
@dynamic totalPrice;
@dynamic lineItems;
@dynamic stations;

@end
