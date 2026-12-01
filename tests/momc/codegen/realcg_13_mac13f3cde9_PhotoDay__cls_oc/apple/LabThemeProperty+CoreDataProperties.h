//
//  LabThemeProperty+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.LabThemeProperty+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface LabThemeProperty (CoreDataProperties)

+ (NSFetchRequest<LabThemeProperty *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *code;
@property (nonatomic) BOOL filterable;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *labId;
@property (nonatomic) int32_t position;
@property (nonatomic) BOOL primary;
@property (nullable, nonatomic, copy) NSString *title;
@property (nullable, nonatomic, copy) NSString *titlePluralize;
@property (nonatomic) int32_t values_count;
@property (nullable, nonatomic, retain) NSSet<Job *> *associatedJobs;
@property (nullable, nonatomic, retain) NSOrderedSet<LabThemePropertyValue *> *themePropertyValueList;

@end

@interface LabThemeProperty (CoreDataGeneratedAccessors)

- (void)addAssociatedJobsObject:(Job *)value;
- (void)removeAssociatedJobsObject:(Job *)value;
- (void)addAssociatedJobs:(NSSet<Job *> *)values;
- (void)removeAssociatedJobs:(NSSet<Job *> *)values;

- (void)insertObject:(LabThemePropertyValue *)value inThemePropertyValueListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromThemePropertyValueListAtIndex:(NSUInteger)idx;
- (void)insertThemePropertyValueList:(NSArray<LabThemePropertyValue *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeThemePropertyValueListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInThemePropertyValueListAtIndex:(NSUInteger)idx withObject:(LabThemePropertyValue *)value;
- (void)replaceThemePropertyValueListAtIndexes:(NSIndexSet *)indexes withThemePropertyValueList:(NSArray<LabThemePropertyValue *> *)values;
- (void)addThemePropertyValueListObject:(LabThemePropertyValue *)value;
- (void)removeThemePropertyValueListObject:(LabThemePropertyValue *)value;
- (void)addThemePropertyValueList:(NSOrderedSet<LabThemePropertyValue *> *)values;
- (void)removeThemePropertyValueList:(NSOrderedSet<LabThemePropertyValue *> *)values;

@end

NS_ASSUME_NONNULL_END
