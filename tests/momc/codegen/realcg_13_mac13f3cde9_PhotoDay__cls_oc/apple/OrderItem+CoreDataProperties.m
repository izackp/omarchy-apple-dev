//
//  OrderItem+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "OrderItem+CoreDataProperties.h"

@implementation OrderItem (CoreDataProperties)

+ (NSFetchRequest<OrderItem *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"OrderItem"];
}

@dynamic addedToCart;
@dynamic autoCompleteTextNode;
@dynamic createdAt;
@dynamic currency;
@dynamic identifier;
@dynamic imageUrl;
@dynamic name;
@dynamic price;
@dynamic quantity;
@dynamic type;
@dynamic cart;
@dynamic digitalDownloadLinks;
@dynamic orderItemProducts;
@dynamic priceSheetItem;

@end
