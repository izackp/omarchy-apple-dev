//
//  OrderItemProduct+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderItemProduct+CoreDataProperties.h"

@implementation OrderItemProduct (CoreDataProperties)

+ (NSFetchRequest<OrderItemProduct *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderItemProduct"];
}

@dynamic contentHash;
@dynamic fullName;
@dynamic identifier;
@dynamic isAdaptiveCrop;
@dynamic layoutId;
@dynamic previewThumbnail;
@dynamic cartItem;
@dynamic layoutActivityTheme;
@dynamic layoutList;
@dynamic nodeList;
@dynamic photo;
@dynamic product;

@end
