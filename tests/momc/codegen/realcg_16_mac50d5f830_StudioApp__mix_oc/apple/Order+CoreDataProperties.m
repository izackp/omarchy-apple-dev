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

@dynamic basicRetouchCount;
@dynamic basicRetouchPrice;
@dynamic basicRetouchTotal;
@dynamic discount;
@dynamic giftCardDiscount;
@dynamic labName;
@dynamic offerDiscount;
@dynamic shipping;
@dynamic subtotal;
@dynamic taxes;
@dynamic orderItemList;

@end
