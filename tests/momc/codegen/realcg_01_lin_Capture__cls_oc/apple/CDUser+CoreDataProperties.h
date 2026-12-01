//
//  CDUser+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".CDUser+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface CDUser (CoreDataProperties)

+ (NSFetchRequest<CDUser *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *accessToken;
@property (nullable, nonatomic, copy) NSDate *created_at;
@property (nullable, nonatomic, copy) NSString *email;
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
@property (nullable, nonatomic, copy) NSString *studioName;
@property (nullable, nonatomic, copy) NSDate *updated_at;
@property (nonatomic) BOOL wantsSMSNotifications;
@property (nullable, nonatomic, retain) NSOrderedSet<JobCapture *> *jobList;

@end

@interface CDUser (CoreDataGeneratedAccessors)

- (void)insertObject:(JobCapture *)value inJobListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromJobListAtIndex:(NSUInteger)idx;
- (void)insertJobList:(NSArray<JobCapture *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeJobListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInJobListAtIndex:(NSUInteger)idx withObject:(JobCapture *)value;
- (void)replaceJobListAtIndexes:(NSIndexSet *)indexes withJobList:(NSArray<JobCapture *> *)values;
- (void)addJobListObject:(JobCapture *)value;
- (void)removeJobListObject:(JobCapture *)value;
- (void)addJobList:(NSOrderedSet<JobCapture *> *)values;
- (void)removeJobList:(NSOrderedSet<JobCapture *> *)values;

@end

NS_ASSUME_NONNULL_END
