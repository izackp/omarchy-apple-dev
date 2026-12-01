//
//  OrderAddress+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderAddress+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderAddress (CoreDataProperties)

+ (NSFetchRequest<OrderAddress *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *city;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *line1;
@property (nullable, nonatomic, copy) NSString *line2;
@property (nullable, nonatomic, copy) NSString *recipient;
@property (nullable, nonatomic, copy) NSString *state;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, copy) NSString *zip;
@property (nullable, nonatomic, retain) Cart *cart;

@end

NS_ASSUME_NONNULL_END
