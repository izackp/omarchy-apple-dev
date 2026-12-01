//
//  OrderItemProduct+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".OrderItemProduct+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface OrderItemProduct (CoreDataProperties)

+ (NSFetchRequest<OrderItemProduct *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int64_t contentHash;
@property (nullable, nonatomic, copy) NSString *fullName;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nonatomic) BOOL isAdaptiveCrop;
@property (nullable, nonatomic, copy) NSString *layoutId;
@property (nullable, nonatomic, retain) NSData *previewThumbnail;
@property (nullable, nonatomic, retain) OrderItem *cartItem;
@property (nullable, nonatomic, retain) LayoutTheme *layoutActivityTheme;
@property (nullable, nonatomic, retain) NSOrderedSet<ProductLayout *> *layoutList;
@property (nullable, nonatomic, retain) NSOrderedSet<ProductNode *> *nodeList;
@property (nullable, nonatomic, retain) GalleryItem *photo;
@property (nullable, nonatomic, retain) PriceSheetItemProduct *product;

@end

@interface OrderItemProduct (CoreDataGeneratedAccessors)

- (void)insertObject:(ProductLayout *)value inLayoutListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromLayoutListAtIndex:(NSUInteger)idx;
- (void)insertLayoutList:(NSArray<ProductLayout *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeLayoutListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInLayoutListAtIndex:(NSUInteger)idx withObject:(ProductLayout *)value;
- (void)replaceLayoutListAtIndexes:(NSIndexSet *)indexes withLayoutList:(NSArray<ProductLayout *> *)values;
- (void)addLayoutListObject:(ProductLayout *)value;
- (void)removeLayoutListObject:(ProductLayout *)value;
- (void)addLayoutList:(NSOrderedSet<ProductLayout *> *)values;
- (void)removeLayoutList:(NSOrderedSet<ProductLayout *> *)values;

- (void)insertObject:(ProductNode *)value inNodeListAtIndex:(NSUInteger)idx;
- (void)removeObjectFromNodeListAtIndex:(NSUInteger)idx;
- (void)insertNodeList:(NSArray<ProductNode *> *)value atIndexes:(NSIndexSet *)indexes;
- (void)removeNodeListAtIndexes:(NSIndexSet *)indexes;
- (void)replaceObjectInNodeListAtIndex:(NSUInteger)idx withObject:(ProductNode *)value;
- (void)replaceNodeListAtIndexes:(NSIndexSet *)indexes withNodeList:(NSArray<ProductNode *> *)values;
- (void)addNodeListObject:(ProductNode *)value;
- (void)removeNodeListObject:(ProductNode *)value;
- (void)addNodeList:(NSOrderedSet<ProductNode *> *)values;
- (void)removeNodeList:(NSOrderedSet<ProductNode *> *)values;

@end

NS_ASSUME_NONNULL_END
