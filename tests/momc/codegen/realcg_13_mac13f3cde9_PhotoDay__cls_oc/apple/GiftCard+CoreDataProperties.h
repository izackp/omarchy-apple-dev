//
//  GiftCard+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".GiftCard+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface GiftCard (CoreDataProperties)

+ (NSFetchRequest<GiftCard *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t amountCents;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSDate *expiration;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *jobID;
@property (nullable, nonatomic, copy) NSString *jobName;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSString *num;
@property (nonatomic) int32_t remainingAmountCents;
@property (nullable, nonatomic, copy) NSString *studioID;
@property (nullable, nonatomic, copy) NSString *studioName;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) Cart *cart;

@end

NS_ASSUME_NONNULL_END
