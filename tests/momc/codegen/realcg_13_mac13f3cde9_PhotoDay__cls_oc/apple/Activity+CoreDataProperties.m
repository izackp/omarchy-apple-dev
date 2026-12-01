//
//  Activity+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Activity+CoreDataProperties.h"

@implementation Activity (CoreDataProperties)

+ (NSFetchRequest<Activity *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Activity"];
}

@dynamic createdAt;
@dynamic deletedAt;
@dynamic identifier;
@dynamic name;
@dynamic updatedAt;
@dynamic associatedJobs;

@end
