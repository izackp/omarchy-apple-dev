//
//  NotificationSessionInfo+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "NotificationSessionInfo+CoreDataProperties.h"

@implementation NotificationSessionInfo (CoreDataProperties)

+ (NSFetchRequest<NotificationSessionInfo *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"NotificationSessionInfo"];
}

@dynamic customerID;
@dynamic deviceID;
@dynamic identifier;
@dynamic originatedHere;

@end
