//
//  UserAlert+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "UserAlert+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface UserAlert (CoreDataProperties)

+ (NSFetchRequest<UserAlert *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *message;
@property (nullable, nonatomic, copy) NSString *referencedChildFullName;
@property (nullable, nonatomic, copy) NSString *referencedFamilyName;
@property (nullable, nonatomic, copy) NSString *referencedUserFullName;
@property (nullable, nonatomic, copy) NSString *userAlertMessageType;
@property (nullable, nonatomic, copy) NSNumber *viewed;
@property (nullable, nonatomic, retain) User *referencedUser;
@property (nullable, nonatomic, retain) User *user;

@end

NS_ASSUME_NONNULL_END
