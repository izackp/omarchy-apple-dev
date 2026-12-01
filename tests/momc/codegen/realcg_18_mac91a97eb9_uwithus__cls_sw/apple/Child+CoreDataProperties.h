//
//  Child+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Child+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Child (CoreDataProperties)

+ (NSFetchRequest<Child *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *available;
@property (nullable, nonatomic, copy) NSDate *availableUntil;
@property (nullable, nonatomic, copy) NSString *color;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nullable, nonatomic, copy) NSDate *lastAvailable;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nullable, nonatomic, copy) NSNumber *muted;
@property (nullable, nonatomic, copy) NSString *photo;
@property (nullable, nonatomic, copy) NSString *statusMessage;
@property (nullable, nonatomic, retain) Family *connectedChildrenInverse;
@property (nullable, nonatomic, retain) Family *family;
@property (nullable, nonatomic, retain) NSSet<Child *> *friends;
@property (nullable, nonatomic, retain) User *madeAvailableBy;

@end

@interface Child (CoreDataGeneratedAccessors)

- (void)addFriendsObject:(Child *)value;
- (void)removeFriendsObject:(Child *)value;
- (void)addFriends:(NSSet<Child *> *)values;
- (void)removeFriends:(NSSet<Child *> *)values;

@end

NS_ASSUME_NONNULL_END
