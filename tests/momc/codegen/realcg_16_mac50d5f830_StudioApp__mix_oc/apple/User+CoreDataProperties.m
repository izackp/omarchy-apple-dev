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

@dynamic accessToken;
@dynamic created_at;
@dynamic email;
@dynamic enabledCredits;
@dynamic enabledOrders;
@dynamic enabledPD100s;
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
@dynamic updated_at;
@dynamic intercomJwt;
@dynamic userHash;
@dynamic wantsSMSNotifications;
@dynamic studioList;

@end
