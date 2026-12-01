//
//  ServerInfo+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "ServerInfo+CoreDataProperties.h"

@implementation ServerInfo (CoreDataProperties)

+ (NSFetchRequest<ServerInfo *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"ServerInfo"];
}

@dynamic detectionBoxesDisabled;
@dynamic didRegisterForPushState;
@dynamic hasRetrievedAnAlertUID;
@dynamic ipAddress;
@dynamic lastAlertUID;
@dynamic lastLogin;

@end
