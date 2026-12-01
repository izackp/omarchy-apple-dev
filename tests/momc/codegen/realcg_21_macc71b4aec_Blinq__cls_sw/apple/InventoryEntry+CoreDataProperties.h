//
//  InventoryEntry+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "InventoryEntry+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface InventoryEntry (CoreDataProperties)

+ (NSFetchRequest<InventoryEntry *> *)fetchRequest;

@property (nullable, nonatomic, copy) NSString *cost;
@property (nullable, nonatomic, copy) NSNumber *currentQuantity;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSString *filterType;
@property (nullable, nonatomic, copy) NSNumber *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nullable, nonatomic, copy) NSNumber *maxPurchasable;
@property (nullable, nonatomic, copy) NSString *name;
@property (nullable, nonatomic, copy) NSNumber *reserved;

@end

NS_ASSUME_NONNULL_END
