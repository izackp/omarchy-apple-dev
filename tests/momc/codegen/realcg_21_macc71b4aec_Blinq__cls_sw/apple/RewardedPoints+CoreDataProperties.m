//
//  RewardedPoints+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "RewardedPoints+CoreDataProperties.h"

@implementation RewardedPoints (CoreDataProperties)

+ (NSFetchRequest<RewardedPoints *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"RewardedPoints"];
}

@dynamic awardDate;
@dynamic identifier;
@dynamic points;
@dynamic reason;

@end
