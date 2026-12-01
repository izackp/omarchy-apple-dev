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

@dynamic basicRetouchItemCount;
@dynamic basicRetouchItemsPriceCents;
@dynamic basicRetouchPriceCents;
@dynamic credit;
@dynamic deliveryNote;
@dynamic estimatedDelivery;
@dynamic giftCardDiscount;
@dynamic handling;
@dynamic identifier;
@dynamic isBulkShip;
@dynamic num;
@dynamic offerDiscount;
@dynamic shipping;
@dynamic status;
@dynamic submittedAt;
@dynamic subtotal;
@dynamic taxes;
@dynamic total;
@dynamic trackingNumber;
@dynamic address;
@dynamic orderItems;

@end
