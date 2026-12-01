//
//  Offer+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Offer+CoreDataProperties.h"

@implementation Offer (CoreDataProperties)

+ (NSFetchRequest<Offer *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Offer"];
}

@dynamic active;
@dynamic code;
@dynamic deleted_;
@dynamic desc;
@dynamic expiration;
@dynamic expired;
@dynamic fixedAmount;
@dynamic fixedPercentage;
@dynamic includesFreeShipping;
@dynamic maxRedemptions;
@dynamic minOrderPrice;
@dynamic offerType;
@dynamic redemptions;
@dynamic cart;
@dynamic studioPromotionList;

@end
