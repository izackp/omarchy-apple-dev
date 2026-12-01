//
//  UserAlert+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "UserAlert+CoreDataProperties.h"

@implementation UserAlert (CoreDataProperties)

+ (NSFetchRequest<UserAlert *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"UserAlert"];
}

@dynamic createdAt;
@dynamic message;
@dynamic referencedChildFullName;
@dynamic referencedFamilyName;
@dynamic referencedUserFullName;
@dynamic userAlertMessageType;
@dynamic viewed;
@dynamic referencedUser;
@dynamic user;

@end
