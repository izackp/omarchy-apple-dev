//
//  RewardedPoints+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "RewardedPoints+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface RewardedPoints (CoreDataProperties)

+ (NSFetchRequest<RewardedPoints *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *awardDate;
@property (nullable, nonatomic, copy) NSNumber *identifier;
@property (nullable, nonatomic, copy) NSString *points;
@property (nullable, nonatomic, copy) NSString *reason;

@end

NS_ASSUME_NONNULL_END
