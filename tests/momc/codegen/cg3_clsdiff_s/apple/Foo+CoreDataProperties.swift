//
//  Foo+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias FooCoreDataPropertiesSet = NSSet

extension Foo {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Foo> {
        return NSFetchRequest<Foo>(entityName: "Bar")
    }

    @NSManaged public var a: String?

}

extension Foo : Identifiable {

}
