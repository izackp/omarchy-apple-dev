//
//  StudioPromotion+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.StudioPromotion+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface StudioPromotion (CoreDataProperties)

+ (NSFetchRequest<StudioPromotion *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL isEnabled;
@property (nullable, nonatomic, copy) NSString *title;
@property (nullable, nonatomic, retain) NSSet<JobFull *> *jobList;
@property (nullable, nonatomic, retain) Offer *offer;

@end

@interface StudioPromotion (CoreDataGeneratedAccessors)

- (void)addJobListObject:(JobFull *)value;
- (void)removeJobListObject:(JobFull *)value;
- (void)addJobList:(NSSet<JobFull *> *)values;
- (void)removeJobList:(NSSet<JobFull *> *)values;

@end

NS_ASSUME_NONNULL_END
