//
//  PriceSheetItem+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "PriceSheetItem+CoreDataProperties.h"

@implementation PriceSheetItem (CoreDataProperties)

+ (NSFetchRequest<PriceSheetItem *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"PriceSheetItem"];
}

@dynamic createdAt;
@dynamic deletedAt;
@dynamic desc;
@dynamic displayPriority;
@dynamic featuredAt;
@dynamic fullName;
@dynamic hasDigitalDownloads;
@dynamic identifier;
@dynamic imageUrl;
@dynamic name;
@dynamic packageBGHack;
@dynamic price;
@dynamic type;
@dynamic updatedAt;
@dynamic parent;
@dynamic purchasableList;
@dynamic subProducts;

@end
