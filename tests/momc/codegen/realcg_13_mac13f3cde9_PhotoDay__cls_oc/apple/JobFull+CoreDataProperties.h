//
//  JobFull+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.JobFull+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface JobFull (CoreDataProperties)

+ (NSFetchRequest<JobFull *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL photosWithTransparency;
@property (nonatomic) BOOL useLogoForThemes;
@property (nullable, nonatomic, retain) NSSet<BackgroundCollection *> *backgroundCollections;
@property (nullable, nonatomic, retain) NSOrderedSet<Background *> *backgroundList;
@property (nullable, nonatomic, retain) Background *featuredBackground;
@property (nullable, nonatomic, retain) Background *lastSelectedBackground;
@property (nullable, nonatomic, retain) NSOrderedSet<StudioPromotion *> *studioPromotionList;

@end

@interface JobFull (CoreDataGeneratedAccessors)

- (void)addBackgroundCollectionsObject:(BackgroundCollection *)value;
- (void)removeBackgroundCollectionsObject:(BackgroundCollection *)value;
- (void)addBackgroundCollections:(NSSet<BackgroundCollection *> *)values;
- (void)removeBackgroundCollections:(NSSet<BackgroundCollection *> *)values;

- (void)insertObject:(Background *)value inBackgroundListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromBackgroundListAtIndex:(NSUInteger)idx;
- (void)insertBackgroundList:(NSArray<Background *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeBackgroundListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInBackgroundListAtIndex:(NSUInteger)idx withObject:(Background *)value;
- (void)replaceBackgroundListAtIndexes:(NSIndexSet *)indexes withBackgroundList:(NSArray<Background *> *)values;
- (void)addBackgroundListObject:(Background *)value;
- (void)removeBackgroundListObject:(Background *)value;
- (void)addBackgroundList:(NSOrderedSet<Background *> *)values;
- (void)removeBackgroundList:(NSOrderedSet<Background *> *)values;

- (void)insertObject:(StudioPromotion *)value inStudioPromotionListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromStudioPromotionListAtIndex:(NSUInteger)idx;
- (void)insertStudioPromotionList:(NSArray<StudioPromotion *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeStudioPromotionListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInStudioPromotionListAtIndex:(NSUInteger)idx withObject:(StudioPromotion *)value;
- (void)replaceStudioPromotionListAtIndexes:(NSIndexSet *)indexes withStudioPromotionList:(NSArray<StudioPromotion *> *)values;
- (void)addStudioPromotionListObject:(StudioPromotion *)value;
- (void)removeStudioPromotionListObject:(StudioPromotion *)value;
- (void)addStudioPromotionList:(NSOrderedSet<StudioPromotion *> *)values;
- (void)removeStudioPromotionList:(NSOrderedSet<StudioPromotion *> *)values;

@end

NS_ASSUME_NONNULL_END
