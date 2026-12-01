//
//  ShippingMethod+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "ShippingMethod+CoreDataProperties.h"

@implementation ShippingMethod (CoreDataProperties)

+ (NSFetchRequest<ShippingMethod *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"ShippingMethod"];
}

@dynamic bulk;
@dynamic desc;
@dynamic holidayCutoffDate;
@dynamic holidayCutoffMessage;
@dynamic identifier;
@dynamic maxTransitDays;
@dynamic minTransitDays;
@dynamic rateCents;
@dynamic showBusinessDays;
@dynamic associatedCarts;

@end
