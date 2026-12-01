//
//  OrderAddress+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderAddress+CoreDataProperties.h"

@implementation OrderAddress (CoreDataProperties)

+ (NSFetchRequest<OrderAddress *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderAddress"];
}

@dynamic city;
@dynamic createdAt;
@dynamic identifier;
@dynamic line1;
@dynamic line2;
@dynamic recipient;
@dynamic state;
@dynamic updatedAt;
@dynamic zip;
@dynamic cart;

@end
