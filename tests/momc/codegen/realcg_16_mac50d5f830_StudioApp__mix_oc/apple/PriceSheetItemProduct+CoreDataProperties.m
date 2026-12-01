//
//  PriceSheetItemProduct+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PriceSheetItemProduct+CoreDataProperties.h"

@implementation PriceSheetItemProduct (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItemProduct *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"PriceSheetItemProduct"];
}

@dynamic bulkMultiplier;
@dynamic createdAt;
@dynamic displayPriority;
@dynamic fullName;
@dynamic identifier;
@dynamic imageUrl;
@dynamic isDigitalDownload;
@dynamic livePreview;
@dynamic name;
@dynamic popularRate;
@dynamic price;
@dynamic themeable;
@dynamic updatedAt;
@dynamic category;
@dynamic orderItemProductList;
@dynamic pispList;

@end
