//
//  Station+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "Station+CoreDataProperties.h"

@implementation Station (CoreDataProperties)

+ (NSFetchRequest<Station *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"Station"];
}

@dynamic abbr;
@dynamic city;
@dynamic identifier;
@dynamic name;
@dynamic order;
@dynamic weather;

@end
