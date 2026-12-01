//
//  OrderBase+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderBase+CoreDataProperties.h"

@implementation OrderBase (CoreDataProperties)

+ (NSFetchRequest<OrderBase *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderBase"];
}

@dynamic cachedBackgroundUrl;
@dynamic cachedPhotoUrl;
@dynamic customerName;
@dynamic identifier;
@dynamic jobName;
@dynamic num;
@dynamic status;
@dynamic submittedAt;

@end
