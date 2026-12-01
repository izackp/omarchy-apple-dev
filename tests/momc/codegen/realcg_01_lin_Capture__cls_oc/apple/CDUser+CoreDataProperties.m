//
//  CDUser+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "CDUser+CoreDataProperties.h"

@implementation CDUser (CoreDataProperties)

+ (NSFetchRequest<CDUser *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"User"];
}

@dynamic accessToken;
@dynamic created_at;
@dynamic email;
@dynamic firstName;
@dynamic hasLoggedInBefore;
@dynamic identifier;
@dynamic isPhotoDay;
@dynamic lastCheckedPolicies;
@dynamic lastLogin;
@dynamic lastName;
@dynamic leaderboardsEnabled;
@dynamic phone;
@dynamic policiesAgreed;
@dynamic policiesAgreedAt;
@dynamic shippingEmail;
@dynamic shippingPhone;
@dynamic stripeId;
@dynamic studioId;
@dynamic studioName;
@dynamic updated_at;
@dynamic wantsSMSNotifications;
@dynamic jobList;

@end
