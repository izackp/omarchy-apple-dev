//
//  OrderReport+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderReport+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderReport (CoreDataProperties)

+ (NSFetchRequest<OrderReport *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t grossAmount;
@property (nonatomic) int32_t studioTotals;
@property (nullable, nonatomic, copy) NSString *type;

@end

NS_ASSUME_NONNULL_END
