//
//  Baz+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias BazCoreDataPropertiesSet = NSSet

extension Baz {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Baz> {
        return NSFetchRequest<Baz>(entityName: "Baz")
    }

    @NSManaged public var b: Foo?

}

extension Baz : Identifiable {

}
