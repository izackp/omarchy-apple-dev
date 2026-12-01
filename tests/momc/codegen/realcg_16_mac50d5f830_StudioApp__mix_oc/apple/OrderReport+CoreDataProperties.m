//
//  OrderReport+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderReport+CoreDataProperties.h"

@implementation OrderReport (CoreDataProperties)

+ (NSFetchRequest<OrderReport *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderReport"];
}

@dynamic grossAmount;
@dynamic studioTotals;
@dynamic type;

@end
