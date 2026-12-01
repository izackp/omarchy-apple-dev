//
//  PriceSheetItemPurchasable+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PriceSheetItemPurchasable+CoreDataProperties.h"

@implementation PriceSheetItemPurchasable (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItemPurchasable *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"PriceSheetItemPurchasable"];
}

@dynamic desc;
@dynamic fullName;
@dynamic identifier;
@dynamic livePreview;
@dynamic name;
@dynamic quantity;
@dynamic product;
@dynamic psi;

@end
