//
//  User+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "User+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface User (CoreDataProperties)

+ (NSFetchRequest<User *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *accessToken;
@property (nullable, nonatomic, copy) NSDate *created_at;
@property (nullable, nonatomic, copy) NSString *email;
@property (nonatomic) BOOL enabledCredits;
@property (nonatomic) BOOL enabledOrders;
@property (nonatomic) BOOL enabledPD100s;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nonatomic) BOOL hasLoggedInBefore;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL isPhotoDay;
@property (nullable, nonatomic, copy) NSDate *lastCheckedPolicies;
@property (nullable, nonatomic, copy) NSDate *lastLogin;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nonatomic) BOOL leaderboardsEnabled;
@property (nullable, nonatomic, copy) NSString *phone;
@property (nonatomic) BOOL policiesAgreed;
@property (nullable, nonatomic, copy) NSDate *policiesAgreedAt;
@property (nullable, nonatomic, copy) NSString *shippingEmail;
@property (nullable, nonatomic, copy) NSString *shippingPhone;
@property (nullable, nonatomic, copy) NSString *stripeId;
@property (nullable, nonatomic, copy) NSString *studioId;
@property (nullable, nonatomic, copy) NSDate *updated_at;
@property (nullable, nonatomic, copy) NSString *intercomJwt;
@property (nullable, nonatomic, copy) NSString *userHash;
@property (nonatomic) BOOL wantsSMSNotifications;
@property (nullable, nonatomic, retain) NSSet<Studio *> *studioList;

@end

@interface User (CoreDataGeneratedAccessors)

- (void)addStudioListObject:(Studio *)value;
- (void)removeStudioListObject:(Studio *)value;
- (void)addStudioList:(NSSet<Studio *> *)values;
- (void)removeStudioList:(NSSet<Studio *> *)values;

@end

NS_ASSUME_NONNULL_END
