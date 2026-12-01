//
//  GalleryItem+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".GalleryItem+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface GalleryItem (CoreDataProperties)

+ (NSFetchRequest<GalleryItem *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nonatomic) int32_t faceCount;
@property (nonatomic) BOOL favorited;
@property (nonatomic) BOOL forbidDownload;
@property (nonatomic) BOOL hasTransparency;
@property (nonatomic) int32_t height;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, copy) NSString *imageUrl;
@property (nullable, nonatomic, copy) NSString *imgName;
@property (nonatomic) int32_t width;
@property (nullable, nonatomic, retain) Job *job;
@property (nullable, nonatomic, retain) NSSet<OrderItemProduct *> *orderItemProductX;
@property (nullable, nonatomic, retain) NSSet<ProductNode *> *productNodeX;

@end

@interface GalleryItem (CoreDataGeneratedAccessors)

- (void)addOrderItemProductXObject:(OrderItemProduct *)value;
- (void)removeOrderItemProductXObject:(OrderItemProduct *)value;
- (void)addOrderItemProductX:(NSSet<OrderItemProduct *> *)values;
- (void)removeOrderItemProductX:(NSSet<OrderItemProduct *> *)values;

- (void)addProductNodeXObject:(ProductNode *)value;
- (void)removeProductNodeXObject:(ProductNode *)value;
- (void)addProductNodeX:(NSSet<ProductNode *> *)values;
- (void)removeProductNodeX:(NSSet<ProductNode *> *)values;

@end

NS_ASSUME_NONNULL_END
