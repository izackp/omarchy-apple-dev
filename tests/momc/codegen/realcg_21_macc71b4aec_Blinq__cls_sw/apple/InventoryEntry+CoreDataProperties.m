//
//  InventoryEntry+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "InventoryEntry+CoreDataProperties.h"

@implementation InventoryEntry (CoreDataProperties)

+ (NSFetchRequest<InventoryEntry *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"InventoryEntry"];
}

@dynamic cost;
@dynamic currentQuantity;
@dynamic desc;
@dynamic filterType;
@dynamic identifier;
@dynamic imageUrl;
@dynamic maxPurchasable;
@dynamic name;
@dynamic reserved;

@end
