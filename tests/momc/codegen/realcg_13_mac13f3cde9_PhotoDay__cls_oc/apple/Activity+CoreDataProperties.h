//
//  Activity+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".Activity+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Activity (CoreDataProperties)

+ (NSFetchRequest<Activity *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSDate *deletedAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) NSSet<Job *> *associatedJobs;

@end

@interface Activity (CoreDataGeneratedAccessors)

- (void)addAssociatedJobsObject:(Job *)value;
- (void)removeAssociatedJobsObject:(Job *)value;
- (void)addAssociatedJobs:(NSSet<Job *> *)values;
- (void)removeAssociatedJobs:(NSSet<Job *> *)values;

@end

NS_ASSUME_NONNULL_END
