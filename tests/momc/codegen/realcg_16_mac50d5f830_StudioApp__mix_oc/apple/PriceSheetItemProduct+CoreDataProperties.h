//
//  PriceSheetItemProduct+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".PriceSheetItemProduct+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface PriceSheetItemProduct (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItemProduct *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t bulkMultiplier;
@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nonatomic) int32_t displayPriority;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nonatomic) BOOL isDigitalDownload;
@property (nonatomic) BOOL livePreview;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) int32_t popularRate;
@property (nonatomic) int32_t price;
@property (nonatomic) BOOL themeable;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) ItemCategory *category;
@property (nullable, nonatomic, retain) NSSet<OrderItemProduct *> *orderItemProductList;
@property (nullable, nonatomic, retain) NSSet<PriceSheetItemPurchasable *> *pispList;

@end

@interface PriceSheetItemProduct (CoreDataGeneratedAccessors)

- (void)addOrderItemProductListObject:(OrderItemProduct *)value;
- (void)removeOrderItemProductListObject:(OrderItemProduct *)value;
- (void)addOrderItemProductList:(NSSet<OrderItemProduct *> *)values;
- (void)removeOrderItemProductList:(NSSet<OrderItemProduct *> *)values;

- (void)addPispListObject:(PriceSheetItemPurchasable *)value;
- (void)removePispListObject:(PriceSheetItemPurchasable *)value;
- (void)addPispList:(NSSet<PriceSheetItemPurchasable *> *)values;
- (void)removePispList:(NSSet<PriceSheetItemPurchasable *> *)values;

@end

NS_ASSUME_NONNULL_END
