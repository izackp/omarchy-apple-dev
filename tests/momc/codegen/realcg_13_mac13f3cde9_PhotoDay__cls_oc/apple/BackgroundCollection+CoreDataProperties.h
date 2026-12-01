//
//  BackgroundCollection+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.BackgroundCollection+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface BackgroundCollection (CoreDataProperties)

+ (NSFetchRequest<BackgroundCollection *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t backgroundCount;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *labId;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSString *studioId;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) Background *firstBackground;
@property (nullable, nonatomic, retain) NSSet<JobFull *> *jobList;

@end

@interface BackgroundCollection (CoreDataGeneratedAccessors)

- (void)addJobListObject:(JobFull *)value;
- (void)removeJobListObject:(JobFull *)value;
- (void)addJobList:(NSSet<JobFull *> *)values;
- (void)removeJobList:(NSSet<JobFull *> *)values;

@end

NS_ASSUME_NONNULL_END
