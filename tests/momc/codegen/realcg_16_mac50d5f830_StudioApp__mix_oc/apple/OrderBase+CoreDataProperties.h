//
//  OrderBase+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderBase+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderBase (CoreDataProperties)

+ (NSFetchRequest<OrderBase *> *)fetchRequest;

@property (nullable, nonatomic, copy) NSString *cachedBackgroundUrl;
@property (nullable, nonatomic, copy) NSString *cachedPhotoUrl;
@property (nullable, nonatomic, copy) NSString *customerName;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *jobName;
@property (nullable, nonatomic, copy) NSString *num;
@property (nullable, nonatomic, copy) NSString *status;
@property (nullable, nonatomic, copy) NSDate *submittedAt;

@end

NS_ASSUME_NONNULL_END
