//
//  OrderLite+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderLite+CoreDataProperties.h"

@implementation OrderLite (CoreDataProperties)

+ (NSFetchRequest<OrderLite *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderLite"];
}

@dynamic advancePay;
@dynamic credit;
@dynamic total;
@dynamic totalWithCredit;

@end
