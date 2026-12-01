//
//  FontAttributes+CoreDataProperties.m
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

#import "FontAttributes+CoreDataProperties.h"

@implementation FontAttributes (CoreDataProperties)

+ (NSFetchRequest<FontAttributes *> *)fetchRequest {
	return [NSFetchRequest fetchRequestWithEntityName:@"FontAttributes"];
}

@dynamic color;
@dynamic stroke;
@dynamic strokeWidth;

@end
