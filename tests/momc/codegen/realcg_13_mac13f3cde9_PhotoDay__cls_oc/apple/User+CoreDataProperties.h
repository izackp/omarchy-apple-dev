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

@property (nonatomic) BOOL acceptedTCPA;
@property (nullable, nonatomic, copy) NSString *accessToken;
@property (nullable, nonatomic, copy) NSDate *created_at;
@property (nullable, nonatomic, copy) NSString *email;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nonatomic) BOOL hasAcceptedTOS;
@property (nonatomic) BOOL hasLoggedInBefore;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSDate *lastLogin;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nullable, nonatomic, copy) NSString *phone;
@property (nullable, nonatomic, copy) NSString *selectedShipping;
@property (nullable, nonatomic, copy) NSString *shippingEmail;
@property (nullable, nonatomic, copy) NSString *shippingPhone;
@property (nullable, nonatomic, copy) NSString *stripeId;
@property (nullable, nonatomic, copy) NSDate *updated_at;
@property (nonatomic) BOOL wantsSMSNotifications;
@property (nullable, nonatomic, retain) NSOrderedSet<Job *> *jobList;
@property (nullable, nonatomic, retain) NSOrderedSet<Cart *> *orderList;
@property (nullable, nonatomic, retain) NSSet<Subject *> *subjectList;
@property (nullable, nonatomic, retain) NSSet<Job *> *subscribedJobList;

@end

@interface User (CoreDataGeneratedAccessors)

- (void)insertObject:(Job *)value inJobListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromJobListAtIndex:(NSUInteger)idx;
- (void)insertJobList:(NSArray<Job *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeJobListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInJobListAtIndex:(NSUInteger)idx withObject:(Job *)value;
- (void)replaceJobListAtIndexes:(NSIndexSet *)indexes withJobList:(NSArray<Job *> *)values;
- (void)addJobListObject:(Job *)value;
- (void)removeJobListObject:(Job *)value;
- (void)addJobList:(NSOrderedSet<Job *> *)values;
- (void)removeJobList:(NSOrderedSet<Job *> *)values;

- (void)insertObject:(Cart *)value inOrderListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromOrderListAtIndex:(NSUInteger)idx;
- (void)insertOrderList:(NSArray<Cart *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeOrderListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInOrderListAtIndex:(NSUInteger)idx withObject:(Cart *)value;
- (void)replaceOrderListAtIndexes:(NSIndexSet *)indexes withOrderList:(NSArray<Cart *> *)values;
- (void)addOrderListObject:(Cart *)value;
- (void)removeOrderListObject:(Cart *)value;
- (void)addOrderList:(NSOrderedSet<Cart *> *)values;
- (void)removeOrderList:(NSOrderedSet<Cart *> *)values;

- (void)addSubjectListObject:(Subject *)value;
- (void)removeSubjectListObject:(Subject *)value;
- (void)addSubjectList:(NSSet<Subject *> *)values;
- (void)removeSubjectList:(NSSet<Subject *> *)values;

- (void)addSubscribedJobListObject:(Job *)value;
- (void)removeSubscribedJobListObject:(Job *)value;
- (void)addSubscribedJobList:(NSSet<Job *> *)values;
- (void)removeSubscribedJobList:(NSSet<Job *> *)values;

@end

NS_ASSUME_NONNULL_END
