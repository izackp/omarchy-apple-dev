//
//  PriceSheetItemPurchasable+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".PriceSheetItemPurchasable+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface PriceSheetItemPurchasable (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItemPurchasable *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL livePreview;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) int32_t quantity;
@property (nullable, nonatomic, retain) PriceSheetItemProduct *product;
@property (nullable, nonatomic, retain) PriceSheetItem *psi;

@end

NS_ASSUME_NONNULL_END
