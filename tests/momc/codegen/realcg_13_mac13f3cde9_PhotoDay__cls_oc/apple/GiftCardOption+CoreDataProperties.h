//
//  GiftCardOption+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".GiftCardOption+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface GiftCardOption (CoreDataProperties)

+ (NSFetchRequest<GiftCardOption *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t amountCents;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSDate *updatedAt;

@end

NS_ASSUME_NONNULL_END
