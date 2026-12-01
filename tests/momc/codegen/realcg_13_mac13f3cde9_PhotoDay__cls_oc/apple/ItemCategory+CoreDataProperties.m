//
//  ItemCategory+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "ItemCategory+CoreDataProperties.h"

@implementation ItemCategory (CoreDataProperties)

+ (NSFetchRequest<ItemCategory *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"ItemCategory"];
}

@dynamic displayPriority;
@dynamic identifier;
@dynamic isDigitalDownloads;
@dynamic key;
@dynamic name;
@dynamic thumbnail;
@dynamic associatedPSIList;

@end
