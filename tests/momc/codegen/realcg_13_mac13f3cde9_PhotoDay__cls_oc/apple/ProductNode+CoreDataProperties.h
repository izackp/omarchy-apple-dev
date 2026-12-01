//
//  ProductNode+CoreDataProperties.h
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import ".ProductNode+CoreDataClass.h"


NS_ASSUME_NONNULL_BEGIN

@interface ProductNode (CoreDataProperties)

+ (NSFetchRequest<ProductNode *> *)fetchRequest NS_SWIFT_NAME(fetchRequest());

@property (nullable, nonatomic, copy) NSNumber *aspect;
@property (nullable, nonatomic, copy) NSNumber *cropBorder;
@property (nullable, nonatomic, copy) NSString *desc;
@property (nullable, nonatomic, copy) NSString *identifier;
@property (nullable, nonatomic, retain) NSData *lastSearchPayload;
@property (nullable, nonatomic, copy) NSString *layoutNodeType;
@property (nullable, nonatomic, copy) NSString *nodeID;
@property (nullable, nonatomic, copy) NSString *nodeKey;
@property (nullable, nonatomic, copy) NSString *overlayUrl;
@property (nullable, nonatomic, copy) NSString *photoID;
@property (nullable, nonatomic, copy) NSString *value;
@property (nullable, nonatomic, retain) Background *background;
@property (nullable, nonatomic, retain) Crop *crop;
@property (nullable, nonatomic, retain) OrderItemProduct *orderItemProduct;
@property (nullable, nonatomic, retain) GalleryItem *photo;

@end

NS_ASSUME_NONNULL_END
