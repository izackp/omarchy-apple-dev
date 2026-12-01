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

@dynamic acceptedTCPA;
@dynamic accessToken;
@dynamic created_at;
@dynamic email;
@dynamic firstName;
@dynamic hasAcceptedTOS;
@dynamic hasLoggedInBefore;
@dynamic identifier;
@dynamic lastLogin;
@dynamic lastName;
@dynamic phone;
@dynamic selectedShipping;
@dynamic shippingEmail;
@dynamic shippingPhone;
@dynamic stripeId;
@dynamic updated_at;
@dynamic wantsSMSNotifications;
@dynamic jobList;
@dynamic orderList;
@dynamic subjectList;
@dynamic subscribedJobList;

@end
