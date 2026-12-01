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

@property (nullable, nonatomic, copy) NSDate *birthDate;
@property (nullable, nonatomic, copy) NSString *contactsHash;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *email;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nullable, nonatomic, copy) NSNumber *isFacebookUser;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nullable, nonatomic, copy) NSNumber *muted;
@property (nullable, nonatomic, copy) NSString *photo;
@property (nullable, nonatomic, copy) NSString *zipCode;
@property (nullable, nonatomic, retain) NSSet<Child *> *childrenMadeAvailable;
@property (nullable, nonatomic, retain) Family *family;
@property (nullable, nonatomic, retain) NSSet<UserAlert *> *referencedByAlerts;
@property (nullable, nonatomic, retain) NSSet<UserAlert *> *userAlerts;

@end

@interface User (CoreDataGeneratedAccessors)

- (void)addChildrenMadeAvailableObject:(Child *)value;
- (void)removeChildrenMadeAvailableObject:(Child *)value;
- (void)addChildrenMadeAvailable:(NSSet<Child *> *)values;
- (void)removeChildrenMadeAvailable:(NSSet<Child *> *)values;

- (void)addReferencedByAlertsObject:(UserAlert *)value;
- (void)removeReferencedByAlertsObject:(UserAlert *)value;
- (void)addReferencedByAlerts:(NSSet<UserAlert *> *)values;
- (void)removeReferencedByAlerts:(NSSet<UserAlert *> *)values;

- (void)addUserAlertsObject:(UserAlert *)value;
- (void)removeUserAlertsObject:(UserAlert *)value;
- (void)addUserAlerts:(NSSet<UserAlert *> *)values;
- (void)removeUserAlerts:(NSSet<UserAlert *> *)values;

@end

NS_ASSUME_NONNULL_END
