//
//  Subject+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.Subject+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Subject (CoreDataProperties)

+ (NSFetchRequest<Subject *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL absent;
@property (nullable, nonatomic, copy) NSString *accessId;
@property (nullable, nonatomic, copy) NSString *addedBy;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *firstName;
@property (nullable, nonatomic, copy) NSString *grade;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *jobId;
@property (nullable, nonatomic, copy) NSString *lastName;
@property (nullable, nonatomic, copy) NSNumber *period;
@property (nullable, nonatomic, copy) NSString *sessionPhotoFileName;
@property (nullable, nonatomic, copy) NSString *sessionPhotoUrl;
@property (nullable, nonatomic, copy) NSString *studentId;
@property (nullable, nonatomic, copy) NSString *teacher;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) Job *associatedJob;
@property (nullable, nonatomic, retain) NSSet<User *> *ownerList;

@end

@interface Subject (CoreDataGeneratedAccessors)

- (void)addOwnerListObject:(User *)value;
- (void)removeOwnerListObject:(User *)value;
- (void)addOwnerList:(NSSet<User *> *)values;
- (void)removeOwnerList:(NSSet<User *> *)values;

@end

NS_ASSUME_NONNULL_END
