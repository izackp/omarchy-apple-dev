//
//  User+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "User+CoreDataProperties.h"

@implementation User (CoreDataProperties)

+ (NSFetchRequest<User *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"User"];
}

@dynamic birthDate;
@dynamic contactsHash;
@dynamic createdAt;
@dynamic email;
@dynamic firstName;
@dynamic fullName;
@dynamic isFacebookUser;
@dynamic lastName;
@dynamic muted;
@dynamic photo;
@dynamic zipCode;
@dynamic childrenMadeAvailable;
@dynamic family;
@dynamic referencedByAlerts;
@dynamic userAlerts;

@end
