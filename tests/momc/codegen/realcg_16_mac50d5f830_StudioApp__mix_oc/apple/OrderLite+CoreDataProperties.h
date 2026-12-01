//
//  OrderLite+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderLite.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderLite (CoreDataProperties)

+ (NSFetchRequest<OrderLite *> *)fetchRequest;

@property (nonatomic) BOOL advancePay;
@property (nonatomic) int32_t credit;
@property (nonatomic) int32_t total;
@property (nonatomic) int32_t totalWithCredit;

@end

NS_ASSUME_NONNULL_END
