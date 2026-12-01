//
//  Offer+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PhotoDayShared.Offer+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface Offer (CoreDataProperties)

+ (NSFetchRequest<Offer *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) BOOL active;
@property (nullable, nonatomic, copy) NSString *code;
@property (nonatomic) BOOL deleted_;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSDate *expiration;
@property (nonatomic) BOOL expired;
@property (nonatomic) int32_t fixedAmount;
@property (nonatomic) int32_t fixedPercentage;
@property (nonatomic) BOOL includesFreeShipping;
@property (nullable, nonatomic, copy) NSNumber *maxRedemptions;
@property (nullable, nonatomic, copy) NSNumber *minOrderPrice;
@property (nullable, nonatomic, copy) NSString *offerType;
@property (nonatomic) int32_t redemptions;
@property (nullable, nonatomic, retain) Cart *cart;
@property (nullable, nonatomic, retain) NSSet<StudioPromotion *> *studioPromotionList;

@end

@interface Offer (CoreDataGeneratedAccessors)

- (void)addStudioPromotionListObject:(StudioPromotion *)value;
- (void)removeStudioPromotionListObject:(StudioPromotion *)value;
- (void)addStudioPromotionList:(NSSet<StudioPromotion *> *)values;
- (void)removeStudioPromotionList:(NSSet<StudioPromotion *> *)values;

@end

NS_ASSUME_NONNULL_END
