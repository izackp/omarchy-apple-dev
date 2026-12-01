//
//  PriceSheetItem+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".PriceSheetItem+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface PriceSheetItem (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItem *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSDate *createdAt;
@property (nullable, nonatomic, copy) NSDate *deletedAt;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nonatomic) int32_t displayPriority;
@property (nullable, nonatomic, copy) NSDate *featuredAt;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nonatomic) BOOL hasDigitalDownloads;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nullable, nonatomic, copy) NSString *name;
@property (nonatomic) int32_t packageBGHack;
@property (nonatomic) int32_t price;
@property (nullable, nonatomic, copy) NSString *type;
@property (nullable, nonatomic, copy) NSDate *updatedAt;
@property (nullable, nonatomic, retain) NSOrderedSet<PriceSheetItem *> *parent;
@property (nullable, nonatomic, retain) NSOrderedSet<PriceSheetItemPurchasable *> *purchasableList;
@property (nullable, nonatomic, retain) NSOrderedSet<PriceSheetItem *> *subProducts;

@end

@interface PriceSheetItem (CoreDataGeneratedAccessors)

- (void)insertObject:(PriceSheetItem *)value inParentAtIndex:(NSUInteger)idx;
- (void)removeObjectFromParentAtIndex:(NSUInteger)idx;
- (void)insertParent:(NSArray<PriceSheetItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeParentAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInParentAtIndex:(NSUInteger)idx withObject:(PriceSheetItem *)value;
- (void)replaceParentAtIndexes:(NSIndexSet *)indexes withParent:(NSArray<PriceSheetItem *> *)values;
- (void)addParentObject:(PriceSheetItem *)value;
- (void)removeParentObject:(PriceSheetItem *)value;
- (void)addParent:(NSOrderedSet<PriceSheetItem *> *)values;
- (void)removeParent:(NSOrderedSet<PriceSheetItem *> *)values;

- (void)insertObject:(PriceSheetItemPurchasable *)value inPurchasableListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromPurchasableListAtIndex:(NSUInteger)idx;
- (void)insertPurchasableList:(NSArray<PriceSheetItemPurchasable *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removePurchasableListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInPurchasableListAtIndex:(NSUInteger)idx withObject:(PriceSheetItemPurchasable *)value;
- (void)replacePurchasableListAtIndexes:(NSIndexSet *)indexes withPurchasableList:(NSArray<PriceSheetItemPurchasable *> *)values;
- (void)addPurchasableListObject:(PriceSheetItemPurchasable *)value;
- (void)removePurchasableListObject:(PriceSheetItemPurchasable *)value;
- (void)addPurchasableList:(NSOrderedSet<PriceSheetItemPurchasable *> *)values;
- (void)removePurchasableList:(NSOrderedSet<PriceSheetItemPurchasable *> *)values;

- (void)insertObject:(PriceSheetItem *)value inSubProductsAtIndex:(NSUInteger)idx;
- (void)removeObjectFromSubProductsAtIndex:(NSUInteger)idx;
- (void)insertSubProducts:(NSArray<PriceSheetItem *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeSubProductsAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInSubProductsAtIndex:(NSUInteger)idx withObject:(PriceSheetItem *)value;
- (void)replaceSubProductsAtIndexes:(NSIndexSet *)indexes withSubProducts:(NSArray<PriceSheetItem *> *)values;
- (void)addSubProductsObject:(PriceSheetItem *)value;
- (void)removeSubProductsObject:(PriceSheetItem *)value;
- (void)addSubProducts:(NSOrderedSet<PriceSheetItem *> *)values;
- (void)removeSubProducts:(NSOrderedSet<PriceSheetItem *> *)values;

@end

NS_ASSUME_NONNULL_END
